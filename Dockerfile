ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.63@sha256:c85f88ff0dd6eb7e5b445635e2baf6e43ad99badd6f1c077643cf2f89dd54c22 AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
