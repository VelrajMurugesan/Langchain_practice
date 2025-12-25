from langchain_community.document_loaders import WikipediaLoader

loader = WikipediaLoader(query="AI Agents", load_max_docs=2)

documents = loader.load()

print(documents)
