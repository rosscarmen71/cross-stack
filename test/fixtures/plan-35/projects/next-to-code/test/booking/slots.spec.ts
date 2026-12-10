import { expect, test } from "vitest";
import { slots } from "../../src/booking";

test("no slots when the shop is closed", () => {
  expect(slots(9, 9)).toEqual([]);
});
