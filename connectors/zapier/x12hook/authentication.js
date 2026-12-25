module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "X12Hook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://x12hook.dev/app",
    },
  ],
  test: {
    url: "https://api.x12hook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "X12Hook ({{bundle.authData.apiKey}})",
};
