import yaml
from src.seg_quality import pipeline

if __name__ == '__main__':
    params_file = './seg_quality_params.yaml'
    with open(params_file) as file:
        params = yaml.safe_load(file)
    
    imagePath = params['params']['seg_quality_prediction']['image']
    segPath = params['params']['seg_quality_prediction']['tumour_segmentation']
    
    config_file = './config/seg_quality/seg_quality_config.yaml'
    with open(config_file) as file:
        config = yaml.safe_load(file)
        
    # start the radiomics extraction process
    radiomics = pipeline.run_radiomics_extraction(config, imagePath, segPath)
      
    # run the prediction  
    result = dict()
    cls, prob = pipeline.run_seg_quality_prediction(radiomics, config)
    result["prob"] = prob
    result["class"] = cls
               