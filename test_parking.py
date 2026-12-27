from parking import parking_fee , is_valid_code

def test_example_115():
    assert parking_fee(5) == 2000



def test_normal_115():
    assert parking_fee(10) == 3000   
    
def test_code_115():
    assert is_valid_code(8,9,13,14) == 1000


#مدت زمان ورودی یک بارگینگ که اگر مدت زمان بیشتر از عددی که مشخص می کنیم باشه باید فلان مقدار هزینه برداخت کنه 