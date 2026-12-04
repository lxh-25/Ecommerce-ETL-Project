import sys
from pathlib import Path
import pandas as pd
import pytest

# 1. 先把路径加进去（必须在导入 src 之前）
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# 2. 现在可以安全导入了
from src.transform import transform_data

# 3. 故意造一条脏数据
@pytest.fixture
def bad_data():
    return pd.DataFrame({
        'price': [100.0, -50.0], 
        'quantity': [2, 1], 
        'invoice_date': ['2023-01-01', '2023-01-01'], 
        'Unnamed: 0': [0, 1]
    })

# 4. 测试函数（必须以 test_ 开头）
def test_negative_price_should_fail(bad_data):
    # 断言：只要运行 transform_data，它必须抛出 ValueError
    with pytest.raises(ValueError, match="发现金额或数量异常！"):
        transform_data(bad_data)