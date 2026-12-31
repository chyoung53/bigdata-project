import pandas as pd

# 17쪽: dtype 없이 읽기
watchlist_df = pd.read_csv("watchlist.csv")
print(watchlist_df["code"].tolist())

# 20쪽: dtype으로 0 지키기
watchlist_df = pd.read_csv("watchlist.csv", dtype={"code": str})
print(watchlist_df["code"].tolist())

# 14쪽: 코드와 이름 짝짓기
print(dict(zip(watchlist_df["code"], watchlist_df["name"])))
