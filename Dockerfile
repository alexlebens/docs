ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.1.7@sha256:15a49523da2c9c2b306f7aa757ce97dbfab7b7aede0fc157e322a2013c01f75c AS build

WORKDIR /docs

COPY . .
RUN zensical build --strict

FROM ${REGISTRY}/library/caddy:2.11.9-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0

ARG APP_VERSION

ENV XDG_CONFIG_HOME=/tmp/caddy-config
ENV XDG_DATA_HOME=/tmp/caddy-data

COPY --from=build --chown=1000:1000 /docs/site /srv
COPY --chown=1000:1000 Caddyfile /etc/caddy/Caddyfile

USER 1000:1000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE 8000

CMD ["caddy", "run", "--config", "/etc/caddy/Caddyfile", "--adapter", "caddyfile"]
