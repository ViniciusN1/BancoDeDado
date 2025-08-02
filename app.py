from pymongo import MongoClient

# Conexão com o MongoDB local
client = MongoClient("mongodb+srv://f94nunes:IsisLouise1@cluster0.djn3qel.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")

# Acessa o banco e a coleção
db = client["meu_banco"]
colecao = db["usuarios"]

# Insere um documento
resultado = colecao.insert_one({"nome": "Vinicius", "idade": 28})

print("ID inserido:", resultado.inserted_id)

# Busca e exibe todos os documentos
for doc in colecao.find():
    print(doc)
