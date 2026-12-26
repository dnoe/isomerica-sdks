module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "ZugHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://zughook.dev/app",
    },
  ],
  test: {
    url: "https://zughook.dev/v1/tenant/me",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "ZugHook ({{bundle.inputData.tenant.id}})",
};
