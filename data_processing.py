import pandas as pd

data ={
    
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [24, None, 22, None],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston'],
    'Salary': [70000, 80000, None, None]
    
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
