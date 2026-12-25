module.exports = {
  key: "post_v1_audit",
  noun: "Request",
  display: {
    label: "Run EU ICS2 Release 3 and US ACAS CBP 7+1 pre-loading securi",
    description: "Run EU ICS2 Release 3 and US ACAS CBP 7+1 pre-loading security readiness audit",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cargohook.dev/v1/audit",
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
