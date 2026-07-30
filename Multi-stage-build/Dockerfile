# Build Stage
FROM ubuntu:latest AS build

WORKDIR /calculator

RUN apt-get update && apt-get install -y golang-go

COPY . .

RUN CGO_ENABLED=0 go build -o /app .

#   CGO_ENABLED=0 → Disables CGO to create a statically linked binary.
#   go build → Compiles the Go application.
#   -o /app → Stores the compiled binary at:

# Runtime Stage

FROM scratch

WORKDIR /calculator

COPY --from=build /app .

ENTRYPOINT ["/calculator/app"]