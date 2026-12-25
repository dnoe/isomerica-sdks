module.exports = {
  key: "post_v1_loopback_sessions",
  noun: "Request",
  display: {
    label: "Allocate ephemeral 2-hour LOOP-* diagnostic station (CLI / v",
    description: "Allocate ephemeral 2-hour LOOP-* diagnostic station (CLI / v1 format)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.as2hook.dev/v1/loopback/sessions",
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
