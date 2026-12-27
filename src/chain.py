from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from ibm_watsonx_ai.foundation_models.utils.enums import DecodingMethods
from langchain_ibm import WatsonxLLM
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory
from src import config


STRICT_PROMPT_TEMPLATE = """Use the information from the document to answer the question at the end.
If you don't know the answer, just say that you don't know; definitely do not try to make up an answer.

{context}

Question: {question}
Answer:"""


def get_llm() -> WatsonxLLM:
    """Initializes the IBM watsonx.ai LLM with deterministic greedy decoding."""
    params = {
        GenParams.DECODING_METHOD: DecodingMethods.GREEDY,
        GenParams.MIN_NEW_TOKENS: 50,
        GenParams.MAX_NEW_TOKENS: 256,
        GenParams.TEMPERATURE: 0.5,
    }

    kwargs = {
        "model_id": config.MODEL_ID,
        "url": config.WATSONX_URL,
        "project_id": config.WATSONX_PROJECT_ID,
        "params": params,
    }
    if config.WATSONX_API_KEY:
        kwargs["apikey"] = config.WATSONX_API_KEY

    return WatsonxLLM(**kwargs)


def create_rag_chain(vector_store) -> ConversationalRetrievalChain:
    """Builds a conversational RAG chain with memory, strict prompt, and source citations."""
    llm = get_llm()
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer",
    )
    prompt = PromptTemplate(
        template=STRICT_PROMPT_TEMPLATE,
        input_variables=["context", "question"],
    )

    return ConversationalRetrievalChain.from_llm(
        llm=llm,
        chain_type="stuff",
        retriever=vector_store.as_retriever(),
        memory=memory,
        return_source_documents=True,
        combine_docs_chain_kwargs={"prompt": prompt},
    )
