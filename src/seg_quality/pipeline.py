import pickle
import time
import numpy as np
import pandas as pd
import os
import json
from pathlib import Path

from src.seg_quality.extract_radiomics import RadiomicsExtractor

def run_radiomics_extraction(config, imagePath: Path | str, segPath: Path | str):
    '''
    Extract and save the radiomic features in a csv file
    '''
    imagePath = Path(imagePath)
    segPath = Path(segPath)
    
    # start the radiomics extraction process
    start_time = time.time()
    
    pyradiomics_config = config["pyradiomics_config"]
    radiomics_extractor = RadiomicsExtractor(pyradiomics_config)
       
         
    if not imagePath.is_file():
        print(f'Image [{imagePath}] is not found.')
        return
                    
    if not segPath.is_file():
        print(f'Mask [{segPath}] is not found.')
        return
    
    print(f"Calculating radiomics...") 
    try:
                    
        radiomics_vector = radiomics_extractor.extract(imagePath, segPath)
                
    except Exception as e:
        print(f'Radiomics extraction failed. Error:\n{e}')
        
    radiomics_df = pd.DataFrame(radiomics_vector, index=[0])  
    print(f"Radiomics extraction completed in {(time.time()-start_time):.4f} seconds") 
    
    # save radiomic features to a csv file
    path_out = Path(config["temp_dir"])
    path_out.mkdir(exist_ok=True)   
    radiomics_df.to_csv(path_out.joinpath("radiomics.csv"), index=False)
      
    return radiomics_df

def run_seg_quality_prediction(radiomics, config):    
    # run the prediction  
    start_time = time.time()
    X_test = radiomics.to_numpy()
    
    modelPath = Path(config["model_paths"])
        
    print(f"Predicting segmentation quality...")
        
    path_model_info = modelPath.joinpath("model_info.json")
    data = json.load(path_model_info.open("r"))
    feat_selected_names = data["KNN"]["feat_selected_names"] 
    feat_selected_idxs = [np.where(np.isin(radiomics.columns.values.tolist(), name))[0][0] for name in feat_selected_names]
    feat_selected_idxs = np.asarray(feat_selected_idxs)
        
    model_filename = modelPath.joinpath('KNN_model.pkl')
    clf = pickle.load(open(model_filename, 'rb'))
    X_test_selected = X_test[:, feat_selected_idxs]
    
    y_pred_proba = clf.predict_proba(X_test_selected)
    y_pred_probability = y_pred_proba[:,1]
    youdenIndex = data["KNN"]["youdenIndex"]
    y_pred = (y_pred_probability>=(youdenIndex-1E-4)).astype(int)
            
    print(f"Segmentation quality prediction completed in {(time.time()-start_time):.4f} seconds")
    print(f"Segmentation Quality: {y_pred[0]} - Probability: {y_pred_probability[0]}")
    
    results = {'Seg_quality_Prediction': int(y_pred[0]),
               'Pred_probability': float(y_pred_probability[0])} 
    
    path_out = Path(config["temp_dir"])
    path_out.mkdir(exist_ok=True) 
    path_out_json = path_out.joinpath("results.json")
    with open(path_out_json, 'w') as f:
        json.dump(results, f, indent=4) 
    
    return y_pred[0], y_pred_probability[0]  
     