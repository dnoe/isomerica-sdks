module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "SpoolHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://spoolhook.dev/app",
    },
  ],
  test: {
    url: "https://api.spoolhook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "SpoolHook ({{bundle.authData.apiKey}})",
};
