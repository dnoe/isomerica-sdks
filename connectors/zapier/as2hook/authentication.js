module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "AS2Hook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://as2hook.dev/app",
    },
  ],
  test: {
    url: "https://api.as2hook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "AS2Hook ({{bundle.authData.apiKey}})",
};
