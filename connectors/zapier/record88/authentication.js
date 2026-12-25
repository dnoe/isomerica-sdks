module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "Record88 API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://record88.dev/app",
    },
  ],
  test: {
    url: "https://record88.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "Record88 ({{bundle.authData.apiKey}})",
};
