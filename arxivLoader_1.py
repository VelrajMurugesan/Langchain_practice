from langchain_community.document_loaders import ArxivLoader

loader = ArxivLoader(query="1706.03762")

documents = loader.load()

print(documents)
