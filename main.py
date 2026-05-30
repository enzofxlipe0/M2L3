from flask import Flask
import random

facts_list: list[str] = [" Muitas pessoas sentem ansiedade ou estresse quando ficam longe do celular."," Muitos jovens já se consideram dependentes do smartphone."," O excesso de telas pode afetar o sono e a concentração.","Muitas pessoas continuam olhando notificações até durante o descanso.","Atividades relaxantes ajudam a diminuir o tempo nas telas.","Sons da natureza podem ajudar no foco e no relaxamento.","A tecnologia possui benefícios, mas deve ser usada com equilíbrio."]

app = Flask(__name__)

@app.route("/")
def home():
    return (
        '<h1>Oi, como vai?</h1>'
        '<a href="/random_fact">Veja um fato aleatório!</a><br>'
        '<a href="/cara_ou_coroa">Jogar Cara ou Coroa!</a>'
    )

@app.route("/random_fact")
def random_fact():
    return f'<p>{random.choice(facts_list)}</p>' '<a href="/arroz">quer saber sobre o arroz?!</a>'

@app.route("/arroz")
def aroz():
    return "<h1>O arroz (Oryza sativa) é o terceiro maior cereal produzido no mundo e a base da alimentação de mais da metade da população global. Cultivado há milênios, ele é fonte vital de energia, carboidratos e minerais. No Brasil, tornou-se um pilar da dieta nacional, sendo o clássico par do feijão.<h1>" '<a href="/">vamos voltar para o inicio?</a>' '<a href="/arroz/feijão">quer saber sobre o feijão?!</a>'

@app.route("/arroz/feijao")
def fejo():
    return "<h1>O feijão é uma leguminosa fundamental na base da alimentação brasileira, correspondendo a um consumo médio de 12,7 kg per capita ao ano. Rico em proteínas, ferro, fibras e vitaminas do complexo B, ele é o par perfeito para o arroz, pois fornece os aminoácidos que faltam no cereal.</h1>"'<a href="/">vamos voltar para o inicio?</a>' '<a href="/arroz">quer saber sobre o arroz?!</a>'

@app.route("/cara_ou_coroa")
def cara_ou_coroa():
    resultado = random.choice(["Cara", "Coroa"])
    return f"<h1>Resultado: {resultado}</h1><a href='/cara_ou_coroa'>Jogar novamente</a><br><a href='/'>Voltar ao início</a>"

app.run(debug=True)
