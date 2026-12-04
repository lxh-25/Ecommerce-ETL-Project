import pandas as pd

def extract_data(file_path, chunk_size):
    # 返回一个迭代器，防止内存溢出
    return pd.read_csv(file_path, chunksize=chunk_size)