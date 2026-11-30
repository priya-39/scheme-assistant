
import streamlit as st
from sentence_transformers import SentenceTransformer

from retrieve import load_chunks, build_index, search
from generate import generate_answer


SIMILARITY_THRESHOLD = 0.45

st.set_page_config(
    page_title="Government Scheme Assistant",
    page_icon="🇮🇳",
    layout="centered"
)


@st.cache_resource
def load_assistant():

    chunks = load_chunks()

    model = SentenceTransformer(
        "paraphrase-multilingual-MiniLM-L12-v2"
    )

    index = build_index(chunks, model)

    return chunks, model, index


st.title("🇮🇳 Government Scheme Assistant")

st.write(
    "Ask questions about Indian Government Schemes "
    "in English or Hindi."
)

st.info(
    "Answers are generated using the government scheme "
    "PDF documents available in the project."
)

question = st.text_area(
    "Enter your question:",
    placeholder="Example: How much financial assistance does PM-KISAN provide?",
    height=100
)

if st.button("Get Answer", type="primary"):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner("Loading documents and searching..."):

                chunks, model, index = load_assistant()

                context, best_score = search(
                    question,
                    model,
                    index,
                    chunks,
                    top_k=5
                )

            st.write(f"Similarity Score: {best_score:.4f}")

            if not context.strip() or best_score < SIMILARITY_THRESHOLD:

                st.warning(
                    "I could not find this information "
                    "in the available documents."
                )

            else:

                st.subheader("Sources")

                seen_sources = set()

                for source in context.split("\n\n"):

                    if source.strip():

                        source_info = source.split("Content:")[0].strip()

                        if source_info not in seen_sources:

                            st.write(source_info)
                            seen_sources.add(source_info)

                with st.spinner("Generating answer..."):

                    answer = generate_answer(question, context)

                st.subheader("Assistant Answer")
                st.write(answer)

        except Exception as e:

            st.error(
                "Something went wrong. Please try again later."
            )

            st.caption(str(e)[:500])
