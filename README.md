# OpenAI Streamlit 챗봇

`gpt-4o-mini`와 OpenAI API를 사용하는 간단한 스트리밍 챗봇입니다.

## 로컬 실행

1. 가상환경을 만들고 패키지를 설치합니다.

   ```bash
   pip install -r requirements.txt
   ```

2. `.streamlit/secrets.toml.example`을 `.streamlit/secrets.toml`로 복사하고 키를 입력합니다.

   ```toml
   OPENAI_API_KEY = "sk-..."
   ```

3. 앱을 실행합니다.

   ```bash
   streamlit run app.py
   ```

## Streamlit Community Cloud 배포

1. 이 폴더를 GitHub 저장소에 올립니다.
2. Streamlit Community Cloud에서 저장소와 `app.py`를 선택해 앱을 만듭니다.
3. 앱의 **Settings → Secrets**에 다음 내용을 저장합니다.

   ```toml
   OPENAI_API_KEY = "sk-..."
   ```

4. 앱을 재시작합니다.

실제 `.streamlit/secrets.toml` 파일은 `.gitignore`에 포함되어 있으므로 GitHub에 커밋하지 마세요.
