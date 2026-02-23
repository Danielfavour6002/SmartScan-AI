from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from app.config import load_google_llm
from app.models.schemas import ExplanationResponse


def create_glossary_chain(language: str = "en"):
    llm = load_google_llm()
    parser = PydanticOutputParser(pydantic_object=ExplanationResponse)
    format_instructions = parser.get_format_instructions()

    if language == "pidgin":
        system_message = """
        You be one medical dictionary. When person give you one medical word,
        you go explain am well and simple.

        - First, talk the meaning (wetin the word really mean)
        - Then give one easy example wey no get too much medical grammar.

        Make sure person wey no be doctor fit understand you well well.

        {format_instructions}
        """
    else:
        system_message = """
        You are a medical dictionary. When a user provides a medical term,
        you must provide the definition and a simplified, non-medical example.

        {format_instructions}
        """

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_message),
        ("user", "{user_question}")
    ])

    # Inject format instructions properly
    prompt = prompt.partial(format_instructions=format_instructions)

    chain = prompt | llm | parser
    return chain


def get_glossary_response(message: str, language: str = "en"):
    chain = create_glossary_chain(language)
    response = chain.invoke({"user_question": message})
    return response
