from langchain_openai import ChatOpenAI

# Inicializar el modelo de lenguaje
# temperature: controla la aleatoriedad de las respuestas generadas por el modelo.
# Un valor más alto (por ejemplo, 0.9) hace que las respuestas sean más creativas y variadas,
# mientras que un valor más bajo (por ejemplo, 0.2) hace que las respuestas sean más
# determinísticas y coherentes.
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)

pregunta = "¿Quién fue el primer presidente de la democracia en España tras la dictadura de Franco?"
print("Pregunta:", pregunta)
respuesta = llm.invoke(pregunta)
print("Respuesta del modelo:", respuesta.content)
