/**
 * @param {string} text - preprocessed packet text
 */
export default function detectPacketFormat (text) {
  const count = regex => (text.match(regex) || []).length;
  const answers = count(/ANSWER:/g);
  const categoryTags = count(/<[^>]*>/g);
  // starts at 1 to skip the "0." added by preprocessing
  const questionNumbers = count(/^ *[1-9]\d?\./gm);

  return {
    // a bonus has three answers but only one number and tag, so allow for up to four answers each
    hasCategoryTags: categoryTags > answers / 4,
    hasQuestionNumbers: questionNumbers > answers / 4
  };
}
