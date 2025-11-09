# syntax=docker/dockerfile:1.4

ARG NODE_VERSION=18-alpine
ARG PNPM_VERSION=8.10.5
ARG APP_HOME=/usr/src/app

##############################
# Base image with pnpm cache #
##############################
FROM node:${NODE_VERSION} AS base

ENV PNPM_HOME="/pnpm" \
    PATH="/pnpm:${PATH}" \
    APP_HOME=${APP_HOME} \
    NODE_ENV=production

RUN corepack enable && corepack prepare pnpm@${PNPM_VERSION} --activate

WORKDIR ${APP_HOME}

##############################
# Dependencies stage         #
##############################
FROM base AS deps

COPY pnpm-lock.yaml pnpm-lock.yaml
COPY package.json package.json

RUN --mount=type=cache,id=pnpm-store,target=/pnpm/store \
    pnpm fetch

##############################
# Build stage                #
##############################
FROM deps AS build

COPY . .

RUN --mount=type=cache,id=pnpm-store,target=/pnpm/store \
    pnpm install --frozen-lockfile --offline && \
    pnpm build

##############################
# Production runtime: Nginx  #
##############################
FROM nginx:1.25-alpine AS production

ARG APP_HOME

COPY --from=build ${APP_HOME}/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

RUN addgroup -S web && adduser -S -G web web && \
    chown -R web:web /usr/share/nginx/html && \
    chmod -R 755 /usr/share/nginx/html

USER web

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD wget -q -O - http://127.0.0.1/ || exit 1

CMD ["nginx", "-g", "daemon off;"]


