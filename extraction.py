from PyPDF2 import PdfReader
from difflib import SequenceMatcher
from transformers import pipeline
from sentence_transformers import SentenceTransformer
import numpy as np
import textwrap


#função para ler o arquivo txt
def read_txt(path):
    with open(path,"r", encoding="utf-8")as f:
        return f.read()

#função para ler o arquivo pdf
def read_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text+=page.extract_text() or ""
    return text

#função para picar o texto
def cut_text(text, size = 1000):
    return [text[i:i+size]for i in range(0,len(text), size)]

#buscando o trecho mais parecido com a pergunta
def search_part_relevant(question, blocks, model_emb, top_n=3):
    emb_question = model_emb.encode(question)
    emb_block = model_emb.encode(blocks)
    similarity = np.dot(emb_block,emb_question)/ (
        np.linalg.norm(emb_block, axis = 1) * np.linalg.norm(emb_question)
    )
    indices = np.argsort(similarity)[::-1][:top_n]
    return " ".join([blocks[i]for i in indices])

#sistema principal

def main():

    print("--------leitor inteligente de arquivos--------")
    path = input("digite o nome do arquivo, ex:nomedoarquivo.txt/pdf")
    if path.endswith(".txt"):
        text = read_txt(path)
    elif path.endswith(".pdf"):
        text = read_pdf(path)
    else:
        print("formato do arquivo não suportado")
        return
    print("\n arquivo carregado com sucesso")
    print(f"tamanho do texto: {len(text)} caracteres. \n")

    #modelos
    print("carregando modelos de IA...")
    model_emb = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    model_generator = pipeline("text2text-generation", model="google/flan-t5-large")
    blocks = cut_text(text)
    print(f"texto dividido {len(blocks)} blocos p/busca inteligente")
    print("digite o qual parte deseja buscar no seu arquivo")
    print("para encerrar e para de pesquisar digite 'sair'")
    while True:
        question = input("faça uma pergunta sobre o texto(ou 'sair' para encerrar)")
        if question.lower() in ["sair", "exit", "quit"]:
            print("encerrando o programa...")
            break 
        #busca aos trechos mais relevantes
        context = search_part_relevant(question, blocks, model_emb)
        #gera uma resposta textual e natural
        prompt = (
        f"baseando-se no texto a seguir, responda de forma completa e natural à pergunta: \n\n"
        f"TEXTO:\n{context}\n\n"
        f"PERGUNTA:{question}\n\n"
        f"RESPOSTA:"
        )
        answer = model_generator(prompt, max_length = 3000, do_sample = True, temperature = 0.7)[0]["generated_text"]
        print("\n resposta:")
        print(textwrap.fill(answer.strip(),width = 90))
        print("\n" + "-" * 90 + "\n")

if  __name__ == "__main__":
    main()