import pandas as pd

def transform_data(chunk):
    # 去空列
    cols_to_drop = [col for col in chunk.columns if 'Unnamed' in col]
    chunk = chunk.drop(columns=cols_to_drop)
    # 转类型与精度
    chunk['price'] = chunk['price'].round(2)
    chunk['invoice_date'] = pd.to_datetime(chunk['invoice_date'], format='mixed')
    
    # DQC 核心拦截断言
    if chunk['price'].min() < 0 or chunk['quantity'].min() <= 0:
        raise ValueError("发现金额或数量异常！")
    return chunk