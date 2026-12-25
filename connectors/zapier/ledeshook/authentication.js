module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "LedesHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://ledeshook.dev/app",
    },
  ],
  test: {
    url: "https://api.ledeshook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "LedesHook ({{bundle.authData.apiKey}})",
};
