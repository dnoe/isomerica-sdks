module.exports = {
  type: "custom",
  fields: [
    {
      key: "apiKey",
      label: "EdifactHook API Key",
      required: true,
      type: "password",
      helpText: "Generate your API key at https://edifacthook.dev/app",
    },
  ],
  test: {
    url: "https://api.edifacthook.dev/v1/usage",
    headers: { Authorization: "Bearer {{bundle.authData.apiKey}}" },
  },
  connectionLabel: "EdifactHook ({{bundle.authData.apiKey}})",
};
