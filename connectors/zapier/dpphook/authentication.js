module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "DPPHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://dpphook.dev/app",
    },
  ],
  test: {
    url: "https://api.dpphook.dev/v1/suite/status",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "DPPHook ({{bundle.inputData.tenant_id}})",
};
