import { expect, test } from "vitest";
import { slots } from "./booking";

test("one slot per opening hour", () => {
  expect(slots(9, 12)).toEqual([9, 10, 11]);
});
