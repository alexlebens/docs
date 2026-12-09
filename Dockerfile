ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.1.6@sha256:5cbe3581f57808251c178b4ec5176f73a4c4189d485b2579d25126a31ea91f9d AS build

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
