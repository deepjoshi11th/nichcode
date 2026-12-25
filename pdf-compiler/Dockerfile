FROM kjarosh/latex:2025.1-basic

ENV TEXMFHOME=/opt/texmf

COPY ./latex/ ./latex
COPY ./prompting/ ./prompting
COPY ./server.py ./
COPY ./models.py ./

RUN tlmgr install sourcesanspro xkeyval moresize anyfontsize csquotes xcolor enumitem titlesec standalone currfile filehook filemod blindtext svn-prov ly1
RUN apk add python3 py3-pip && \
    pip3 install --no-cache-dir --break-system-packages fastapi uvicorn && \
    rm -rf /var/lib/apt/lists/*

EXPOSE 8000

CMD ["sh", "-c", "uvicorn server:app --host 0.0.0.0 --port ${PORT:-80}"]