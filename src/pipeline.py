import logging
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

def run_pipeline(config):
    logging.basicConfig(filename='etl_run.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logging.info("=== ETL 任务开始 ===")
    
    total_rows = 0
    try:
        for i, chunk in enumerate(extract_data(config.DATA_PATH, config.CHUNK_SIZE)):
            logging.info(f"处理第 {i+1} 块数据...")
            cleaned = transform_data(chunk)
            load_data(cleaned, config.DB_URL, 'taobao_clean_orders')
            total_rows += len(cleaned)
            
        logging.info(f"=== 任务成功，共写入 {total_rows} 行 ===")
        print(f"成功入库 {total_rows} 行")
    except Exception as e:
        logging.error(f"任务失败: {e}")
        print(f"出错: {e}")