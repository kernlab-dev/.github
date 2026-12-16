GO ?= go

.PHONY: build fmt vet test lint

build:
	$(GO) build ./...

fmt:
	gofmt -w .

vet:
	$(GO) vet ./...

test:
	$(GO) test -race ./...

lint:
	golangci-lint run
