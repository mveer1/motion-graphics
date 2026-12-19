/*
 * Measured spoken-word cue map for chest-training-guide.
 * Snaps every visual transition, callout, and biomechanics cue via Studio.cues.fromWords().
 */
(function (global) {
  'use strict';
  global.buildChestCues = function (Studio) {
    return Studio.cues.fromWords({
      s1: 0,
      s1_past30:    { say: 'thirty degrees',        after: 's1',           fallback: 1.39 },
      s1_shoulders: { say: 'front shoulders',       after: 's1_past30',    fallback: 3.52 },
      s1_inside:    { say: 'inside your chest',     after: 's1_shoulders', fallback: 5.57 },

      s2: 8.60,
      s2_pec:       { say: 'pectoralis major',      after: 's2',           fallback: 8.97 },
      s2_clav:      { say: 'collarbone',            after: 's2_pec',       fallback: 11.61 },
      s2_stern:     { say: 'breastbone',            after: 's2_clav',      fallback: 12.20 },
      s2_arm:       { say: 'upper arm',             after: 's2_stern',     fallback: 13.60 },
      s2_moves:     { say: 'moderate inclines',     after: 's2_arm',       fallback: 15.60 },
      s2_helpers:   { say: 'Front shoulders',       after: 's2_moves',     fallback: 21.55 },
      s2_triceps:   { say: 'triceps',               after: 's2_helpers',   fallback: 22.97 },
      s2_serratus:  { say: 'rib serratus',          after: 's2_triceps',   fallback: 24.00 },

      s3: 27.00,
      s3_flat:      { say: 'zero degrees',          after: 's3',           fallback: 27.63 },
      s3_mid:       { say: 'middle and lower',      after: 's3_flat',      fallback: 29.80 },
      s3_studies:   { say: 'fourteen studies',      after: 's3_mid',       fallback: 32.15 },
      s3_triceps:   { say: 'triceps together',      after: 's3_studies',   fallback: 36.01 },
      s3_db:        { say: 'Free dumbbells',        after: 's3_triceps',   fallback: 37.84 },
      s3_biceps:    { say: 'biceps steadied',       after: 's3_db',        fallback: 39.66 },

      s4: 42.325,
      s4_30:        { say: 'thirty degrees',        after: 's4',           fallback: 42.77 },
      s4_align:     { say: 'line up straight',      after: 's4_30',        fallback: 45.69 },
      s4_peak:      { say: 'sensors peaked',        after: 's4_align',     fallback: 50.76 },
      s4_45:        { say: 'front shoulders spiked', after: 's4_peak',     fallback: 52.38 },
      s4_rehook:    { say: 'Does incline',          after: 's4_45',        fallback: 55.74 },

      s5: 59.95,
      s5_44:        { say: 'Smith incline',         after: 's5',           fallback: 63.39 },
      s5_upper:     { say: 'grew upper chest',      after: 's5_44',        fallback: 64.39 },
      s5_mid:       { say: 'Middle chest matched',  after: 's5_upper',     fallback: 67.35 },
      s5_diff:      { say: 'differ from free',      after: 's5_mid',       fallback: 71.99 },

      s6: 74.825,
      s6_rehook:    { say: 'dumbbell flies match',  after: 's6',           fallback: 75.92 },
      s6_whole:     { say: 'barbell bench beat',    after: 's6_rehook',    fallback: 80.34 },
      s6_stretch:   { say: 'stretched bottom',      after: 's6_whole',     fallback: 85.02 },
      s6_biceps:    { say: 'biceps steadied',       after: 's6_stretch',   fallback: 88.33 },

      s7: 90.725,
      s7_not:       { say: 'actual growth',         after: 's7',           fallback: 91.75 },
      s7_equal:     { say: 'trained men',           after: 's7_not',       fallback: 94.97 },
      s7_sites:     { say: 'inner',                 after: 's7_equal',     fallback: 98.44 },
      s7_lever:     { say: 'tension at full',       after: 's7_sites',     fallback: 104.92, offset: -0.95 },

      s8: 106.975,
      s8_home:      { say: 'Two small trials',      after: 's8',           fallback: 108.56 },
      s8_match:     { say: 'matched scaled',        after: 's8_home',      fallback: 109.86 },
      s8_biceps:    { say: 'biceps grew only',      after: 's8_match',     fallback: 114.39 },
      s8_line:      { say: 'Brace hips straight',   after: 's8_biceps',    fallback: 116.48 },
      s8_sag:       { say: 'lower back sag',        after: 's8_line',      fallback: 120.00 },

      s9: 121.80,
      s9_wide:      { say: 'flare',                 after: 's9',           fallback: 122.73 },
      s9_narrow:    { say: 'narrower hands',        after: 's9_wide',      fallback: 127.68 },
      s9_tri:       { say: 'chest and triceps',     after: 's9_narrow',    fallback: 129.70 },
      s9_fan:       { say: 'trains the whole fan',  after: 's9_tri',       fallback: 133.84 },

      s10: 136.375,
      s10_sets:     { say: 'weekly hard sets',      after: 's10',          fallback: 138.71 },
      s10_nocut:    { say: 'proven cutoff',         after: 's10_sets',     fallback: 142.94 },
      s10_load:     { say: 'light or heavy loads',  after: 's10_nocut',    fallback: 144.78 },
      s10_freq:     { say: 'one to three days',     after: 's10_load',     fallback: 148.41 },

      s11: 151.30,
      s11_incline:  { say: 'moderate',              after: 's11',          fallback: 152.99 },
      s11_fly:      { say: 'dumbbell flies',        after: 's11_incline',  fallback: 154.97 },
      s11_fail:     { say: 'close to failure',      after: 's11_fly',      fallback: 157.04 },
      s11_cb:       { say: 'feed your chest fan',   after: 's11_fail',     fallback: 160.17 },
      s11_endcue:   { say: 'take over',             after: 's11_cb',       fallback: 162.52 },
      end: 166.90
    });
  };
})(typeof window !== 'undefined' ? window : globalThis);
