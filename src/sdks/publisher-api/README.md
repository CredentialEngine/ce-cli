# Publisher API Python SDK

The SDK uses OpenAPI Generator 7.26.0 with the Python generator and `library=httpx2`.

- `swagger.json`: API specification.
- `package.json`, `package-lock.json`, `openapitools.json`: pinned generator configuration.
- `generate-client.cmd`: generation script.
- `generated-client/publisher_client`: generated Python package; do not edit by hand.

## Regenerate

Install Node.js and Java, refresh `swagger.json` from the API host, and run from this directory:

```cmd
npm ci
generate-client.cmd
```

For a clean generation, remove the existing `generated-client` folder first. Do not commit `node_modules`.

## Install

From the repository root:

```cmd
python -m pip install -e ".[dev]"
python -c "import publisher_client; print(publisher_client.__file__)"
```

The root distribution includes the SDK. Do not install the generated client separately.

The Publisher adapter uses generated request serializers with synchronous httpx2 transport, explicit bearer authentication, JSON response handling, and multipart uploads with indexed classification fields. This preserves the API contract when a response is not accurately declared in Swagger.
