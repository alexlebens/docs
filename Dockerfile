ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.1.1@sha256:bbf861cb690805bc8a5adc396256e5a713ee187b08c3bcaaeeda8d22813a9471 AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build && chown -R 1000:1000 /docs

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
