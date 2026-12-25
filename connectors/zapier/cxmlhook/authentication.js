module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "CxmlHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://cxmlhook.dev/app",
    },
  ],
  test: {
    url: "https://api.cxmlhook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "CxmlHook ({{bundle.authData.apiKey}})",
};
