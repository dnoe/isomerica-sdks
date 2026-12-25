module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "GpsHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://gpshook.dev/app",
    },
  ],
  test: {
    url: "https://api.gpshook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "GpsHook ({{bundle.authData.apiKey}})",
};
