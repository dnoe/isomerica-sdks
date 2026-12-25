module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "OcppHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://ocpphook.dev/app",
    },
  ],
  test: {
    url: "https://api.ocpphook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "OcppHook ({{bundle.authData.apiKey}})",
};
