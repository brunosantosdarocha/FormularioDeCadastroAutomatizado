#programa para preenchimento de formulario e armazenamento em uma tabela SQLITE

#importando as bibliotecas necessarias para o funcionamento do programa

import pandas as pd
import streamlit as st
import sqlite3





# criando uma conexao com o banco de dados
conn = sqlite3.connect('dados.db')
conex = conn.cursor()


#Criando tabela com os campos
# 1. Primeiro você estabelece a conexão fora da função
conn = sqlite3.connect('dados.db', check_same_thread=False)


conex = conn.cursor() 
    
    # O comando execute PRECISA estar alinhado com o 'conex' acima
conex.execute("""
        CREATE TABLE IF NOT EXISTS dados ( 
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL,
            cidade TEXT NOT NULL,
            graduacao TEXT NOT NULL,
            telefone TEXT NOT NULL
                  
        )
    """)


#CRIANDO FORMULARIO
#st.form("formulario") #criando o formulario
with st.form("formulario",clear_on_submit=True): #tudo que estiver recuado (com espaços) pertence ao formulario

                #TITULO
    st.title(" FORMULARIO DE CADASTRO")





    #CAMPOS PARA ENTRADA DE DADOS

    #Campo para entrada de nome
    nome = st.text_input("Nome do Candidato")
    #Campo para entrada de idade, com limite minimo e maximo
    idade = st.number_input("Idade do Candidato" , min_value=0, max_value=100, format="%d") #campo para entrada de idade, com limite minimo e maximo
    #Campo para entrada de cidade
    cidade = st.text_input("Cidade do Candidato")
    #Campo para entrada de graduacao
    graduacao = st.text_input("Graduação do Candidato")
    #Campo para entrada de telefone
    telefone = st.text_input("Telefone do Candidato") #campo para entrada de telefone, com limite minimo e maximo
    #Botao para salvar os dados do formulario na tabela do banco de dados
    salvar = st.form_submit_button("Salvar") #botao para salvar os dados do formulario


    if salvar: #(SE O BOTÃO SALVAR FOR APERTADO FAÇA):
        
        
        #CONECTE COM O BANDO DE DADOS
        conn = sqlite3.connect('dados.db')
        conex = conn.cursor()
        #comando para inserir dados na tabela
        #aqui os dados sao armazenados em todos os campos do formulario de uma vez.
        conex.execute("INSERT INTO dados (nome, idade, cidade, graduacao, telefone) VALUES (?, ?, ?, ?, ?)", (nome, idade, cidade, graduacao, telefone))
        conn.commit()
        

        #MENSAGEM DE CONFIRMAÇÃO
        st.success ("Cadastrado com  Sucesso !")

        #EXIBINDO OS DADOS DA TABELA

        #DF = DATAFRAME, LEIA A QUERIE (SELECT * FROM DADOS) E ARMAZENE EM UM DATAFRAME, PARA EXIBIR OS DADOS DA TABELA EM FORMA DE DATAFRAME NO STREAMLIT
        df = pd.read_sql_query("SELECT * FROM dados", conn) #comando para ler os dados da tabela e armazenar em um dataframe
        st.dataframe(df) #exibindo os dados da tabela em forma de dataframe no






