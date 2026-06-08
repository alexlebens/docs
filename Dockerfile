ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.44 as build

WORKDIR /docs

COPY . .
RUN zensical build

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
