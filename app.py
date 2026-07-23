import streamlit as st
from openai import OpenAI


MODEL = "gpt-4o-mini"
SYSTEM_PROMPT = (
    "당신은 친절하고 정확한 AI 어시스턴트입니다. "
    "사용자가 사용한 언어로 자연스럽고 명확하게 답변하세요."
)


st.set_page_config(
    page_title="OpenAI 챗봇",
    page_icon="💬",
    layout="centered",
)

st.title("💬 OpenAI 챗봇")
st.caption(f"OpenAI API · {MODEL}")


def get_api_key() -> str | None:
    """Streamlit Secrets에서 API 키를 안전하게 가져옵니다."""
    try:
        return st.secrets["OPENAI_API_KEY"]
    except (KeyError, FileNotFoundError):
        return None


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "안녕하세요! 무엇을 도와드릴까요?",
        }
    ]

with st.sidebar:
    st.header("설정")
    st.write(f"모델: `{MODEL}`")
    if st.button("대화 초기화", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "대화가 초기화되었습니다. 무엇을 도와드릴까요?",
            }
        ]
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("메시지를 입력하세요")

if prompt:
    api_key = get_api_key()
    if not api_key:
        st.error(
            "OPENAI_API_KEY가 설정되지 않았습니다. "
            "Streamlit Community Cloud의 App settings → Secrets에 API 키를 추가해 주세요."
        )
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    client = OpenAI(api_key=api_key)

    def stream_response():
        stream = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *st.session_state.messages,
            ],
            stream=True,
        )
        for chunk in stream:
            text = chunk.choices[0].delta.content
            if text:
                yield text

    with st.chat_message("assistant"):
        try:
            response = st.write_stream(stream_response())
        except Exception as error:
            st.error("응답을 생성하지 못했습니다. API 키, 사용 한도, 네트워크 상태를 확인해 주세요.")
            st.caption(f"오류: {error}")
        else:
            st.session_state.messages.append(
                {"role": "assistant", "content": response}
            )
