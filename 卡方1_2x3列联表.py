from scipy import stats

data = [[50, 50, 50],
        [50, 50, 50]]

chi2, pval, dof, expctd = stats.chi2_contingency(data)

# print(sum(data[0]),sum(data[1]))
print('卡方统计量：', chi2)

print('p值：', pval)

print('自由度：', dof)

print('期望值：', expctd)

# 与显著性水平比较（α = 0.05）
if pval < 0.05:
    print(f"P < 0.05，结果显著，拒绝 H0，两个因素不独立（存在关联），犯错误的概率为{pval:.3e}")
else:
    print(f"P = {pval:.3e} >= 0.05，结果不显著，不拒绝 H0")
    print("即：没有足够证据表明两个因素相关，可认为相互独立")
