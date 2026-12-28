from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

text = """Python data science visualization analytics machine learning
Matplotlib Seaborn Plotly charts research data visualization Python"""
cloud = WordCloud(width=1000,height=500,background_color="white",
                  stopwords=STOPWORDS,collocations=False).generate(text)
plt.figure(figsize=(12,6))
plt.imshow(cloud,interpolation="bilinear")
plt.axis("off")
plt.savefig("wordcloud.png",dpi=200)
plt.show()
