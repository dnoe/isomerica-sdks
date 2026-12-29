module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "RailHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://railhook.dev/app",
    },
  ],
  test: {
    url: "https://api.railhook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "RailHook ({{bundle.inputData.plan}})",
};
