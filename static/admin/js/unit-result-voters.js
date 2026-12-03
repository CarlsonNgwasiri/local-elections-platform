(function ($) {
  "use strict";

  $(document).on("change", "#id_polling_unit", function () {
    const unitId = $(this).val();
    const field = $("#id_registered_voters");
    const endpoint = field.attr("data-unit-voter-url");
    if (!unitId || !endpoint) return;

    const previousAutoValue = field.data("autoValue");
    const currentValue = field.val();
    // Do not overwrite a number the admin has intentionally edited.
    if (currentValue && String(currentValue) !== String(previousAutoValue ?? "")) return;

    const url = endpoint.replace(/0\/$/, `${unitId}/`);
    fetch(url, { credentials: "same-origin", headers: { "X-Requested-With": "XMLHttpRequest" } })
      .then((response) => {
        if (!response.ok) throw new Error("Could not load this unit's voter count.");
        return response.json();
      })
      .then((data) => {
        field.val(data.registered_voters).data("autoValue", data.registered_voters);
      })
      .catch((error) => console.error(error));
  });
})(django.jQuery);
