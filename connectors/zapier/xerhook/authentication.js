module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "XerHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://xerhook.dev/app",
    },
  ],
  test: {
    url: "https://api.xerhook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "XerHook ({{bundle.authData.apiKey}})",
};
