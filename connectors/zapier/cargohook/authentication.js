module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "CargoHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://cargohook.dev/app",
    },
  ],
  test: {
    url: "https://api.cargohook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "CargoHook ({{bundle.authData.apiKey}})",
};
