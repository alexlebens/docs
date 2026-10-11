ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.69@sha256:9d4e77bc52688a76ef3aaec314964d977b431b9550e85c242c0b11309cd68f52 AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build && chown -R 1000:1000 /docs

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
