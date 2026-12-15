# IIR API Python SDK

The SDK uses OpenAPI Generator 7.26.0 with the Python generator and `library=httpx2`.

- `swagger.json`: API specification.
- `package.json`, `package-lock.json`, `openapitools.json`: pinned generator configuration.
- `generate-client.cmd`: generation script.
- `generated-client/iir_client`: generated Python package; do not edit by hand.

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
python -c "import iir_client; print(iir_client.__file__)"
```

The root distribution includes the SDK. Do not install the generated client separately.

The IIR adapter uses generated request serializers and models with synchronous httpx2 transport. It preserves form-urlencoded POST bodies (including repeated verification method IDs), bearer authentication, and raw JSON responses. The Swagger document declares a single challenge object, but the live API returns an array; the adapter handles both shapes.
