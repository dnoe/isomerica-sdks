module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "EpcisHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://epcishook.dev/app",
    },
  ],
  test: {
    url: "https://api.epcishook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "EpcisHook ({{bundle.inputData.plan}})",
};
