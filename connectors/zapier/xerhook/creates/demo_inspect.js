module.exports = {
  key: "demo_inspect",
  noun: "Request",
  display: {
    label: "Unauthenticated 64 KiB sandbox schedule parser and DCMA insp",
    description: "Unauthenticated 64 KiB sandbox schedule parser and DCMA inspector",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.xerhook.dev/v1/demo/inspect",
        method: "POST",
        headers: {
          Authorization: `Bearer ${bundle.authData.apiKey}`,
          "Content-Type": "application/json",
        },
        body: bundle.inputData.payload_json ? JSON.parse(bundle.inputData.payload_json) : undefined,
      });
      return res.data;
    },
    sample: { ok: true },
  },
};
