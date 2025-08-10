from dotenv import load_dotenv
import os

load_dotenv()

from langchain.chains.retrieval import create_retrieval_chain
from langchain import hub

from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.chains.history_aware_retriever import create_history_aware_retriever
from langchain_chroma import Chroma


def run_llm(query: str, chat_history: list[dict[str, any]] = []):
    embeaddings = OpenAIEmbeddings(model="text-embedding-3-small")
    docsearch = Chroma(
        collection_name="langchain-doc-index",
        embedding_function=embeaddings,
        persist_directory="./chroma_db"
    )
    chat = ChatOpenAI(verbose=True, temperature=0)

    retrieve_qa_chat_prompt = hub.pull("langchain-ai/retrieval-qa-chat")
    stuff_documents_chain = create_stuff_documents_chain(chat, retrieve_qa_chat_prompt)

    rephrase_prompt = hub.pull("langchain-ai/chat-langchain-rephrase")
    history_aware_retriever = create_history_aware_retriever(
        llm=chat, retriever=docsearch.as_retriever(), prompt=rephrase_prompt
    )

    qa = create_retrieval_chain(
        retriever=history_aware_retriever,
        combine_docs_chain=stuff_documents_chain,
    )

    result = qa.invoke({"input": query, "chat_history": chat_history})
    new_result = {
        "query": result["input"],
        "result": result["answer"],
        "source_documents": result["context"]
    }
    return new_result

if __name__ == "__main__":
    response = run_llm("What Brian have made?")
    print(response["result"])