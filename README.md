# crud-mongodb-python

projeto simples em python utilizando **mongodb** para praticar operações de banco de dados.
o sistema simula uma biblioteca, permitindo inserir, buscar, atualizar e deletar livros em uma coleção.

---

## 🛠 funcionalidades

* **create**: inserir novos livros na coleção.
* **read**: buscar livros por título, gênero ou autor.
* **update**: atualizar informações de um livro existente.
* **delete**: remover livros da coleção.

---

## 📚 tecnologias

* [python 3](https://www.python.org/)
* [pymongo](https://pymongo.readthedocs.io/en/stable/)
* [mongodb](https://www.mongodb.com/)

---

## 🚀 como executar

1. certifique-se de que o **mongodb** esteja rodando localmente na porta padrão (`localhost:27017`).
2. clone este repositório:

   ```bash
   git clone https://github.com/gutoxcx/crud-mongodb-python.git
   cd crud-mongodb-python
   ```
3. instale as dependências:

   ```bash
   pip install pymongo
   ```
4. execute o programa:

   ```bash
   python app.py
   ```

---

## 🔍 exemplo de uso

```python
# buscar um livro específico
query_busca = {'titulo': 'O Hobbit'}
encontrar_livro(query_busca)

# inserir um novo livro
meu_livro = {
    'titulo': 'Fogo e Sangue',
    'autor': 'George R. R. Martin',
    'ano_publicacao': '1996',
    'genero': 'Fantasia'
}
inserir_livro(meu_livro)
```

---

## 🎯 aprendizado

este projeto foi desenvolvido como exercício prático de prova da disciplina de banco de dados.
me ajudou a consolidar conceitos de **crud**, integração **python + mongodb**, e manipulação de coleções.
