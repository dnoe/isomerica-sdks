module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "JoinHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://joinhook.dev/app",
    },
  ],
  test: {
    url: "https://api.joinhook.dev/v1/suite/status",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "JoinHook ({{bundle.inputData.tenant_id}})",
};
