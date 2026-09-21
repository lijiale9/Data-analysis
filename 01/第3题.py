import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor

#加载数据集
try:
    from ISLP import load_data
    carseats = load_data('Carseats')
except ImportError:
    #备用加载方式
    print("请先安装 ISLP 库或提供本地 Carseats 数据集")

#建立多元线性回归模型
#响应变量:Sales,自变量:Price,Income,Advertising,ShelveLoc
model = smf.ols('Sales ~ Price + Income + Advertising + ShelveLoc', data=carseats).fit()

#提取模型拟合报告
print(model.summary())

#问题1：基准组是ShelveLoc[Bad]
#问题2：假设 ShelveLoc[Good] 的系数为β。其商业含义是在保持Price、Income和Advertising不变的情况下，货架位置为“Good”的商店，其销售额平均比货架位置为“Bad”的商店高出β个单位。这表明良好的货架位置对提升销售额有显著的正向作用。
#问题3：代码实现
#提取自变量矩阵
#X = carseats[['Price', 'Income', 'Advertising', 'ShelveLoc']]
#X = pd.get_dummies(X, drop_first=True)#将ShelveLoc转换为哑变量
#X = sm.add_constant(X)#添加常数项

#计算VIF
#vif_data = pd.DataFrame()
#vif_data["Variable"] = X.columns
#vif_data["VIF"] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]
#print(vif_data)
