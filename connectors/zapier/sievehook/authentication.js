module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "SieveHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://sievehook.dev/app",
    },
  ],
  test: {
    url: "https://api.sievehook.dev/v1/suite/status",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "SieveHook ({{bundle.inputData.tenant_id}})",
};
