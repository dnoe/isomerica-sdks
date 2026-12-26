module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "MapHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://maphook.dev/app",
    },
  ],
  test: {
    url: "https://api.maphook.dev/v1/suite/status",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "MapHook ({{bundle.inputData.tenant_id}})",
};
