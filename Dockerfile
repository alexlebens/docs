ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.58@sha256:3e92dbf128e6af759b36bfba10f916d323bc106209334f315b009b2150c2ce8a AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
