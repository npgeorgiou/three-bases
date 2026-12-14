const DECKS = {
  tagma:{name:'Tagma',fac:'t',list:[]},
  horde:{name:'Ashfang Horde',fac:'h',list:[]},
  exanimati:{name:'Exanimati',fac:'x',list:[]},
  siegeworks:{name:'Siegeworks',fac:'g',list:[]},
  arcanists:{name:'Arcanists',fac:'r',list:[]},
  wanderers:{name:'Wanderers',fac:'w',list:[]},
  echoes:{name:'Echoes',fac:'e',list:[]},
  monoliths:{name:'Monoliths',fac:'m',list:[]},
  horologers:{name:'Horologers',fac:'c',list:[]},
  sunfeeders:{name:'Sunfeeders',fac:'d',list:[]},
  impi:{name:'Impi',fac:'a',list:[]},
  hospice:{name:'Hospice Knights',fac:'b',list:[]},
  starpriests:{name:'Star Priests',fac:'s',list:[]},
  rootkin:{name:'Rootkin',fac:'o',list:[]},
  longguns:{name:'The Long Guns',fac:'l',list:[]},
};
/** Premade decks: each built around one side of its faction. */
const PREMADE_VERSION = 9;   // raising it replaces the premade decks stored in a browser with these lists
const PREMADE = [
  { id: 'p-t1', name: 'Tagma — Shield Line', cards: { pavisarios: 3, stratiotes: 3, skoutatoi: 3, kontarioi: 3, hiereus: 3, komes: 3, menavlatoi: 3, thureophoroi: 3, strategos: 2, synaspismos: 3, hodegetria: 2 } },
  { id: 'p-t2', name: 'Tagma — Riders and Archers', cards: { kursor: 3, mandator: 3, stratiotes: 3, toxotes: 3, tourmarches: 3, kavallarios: 3, sphendonetes: 2, hippotoxotai: 3, reform: 3, annona: 3, greekfire: 2 } },
  { id: 'p-h1', name: 'Ashfang Horde — Warhorns', cards: { warhorn: 3, gutsack: 3, fleshshield: 3, bilebloater: 3, undyingreaver: 3, carrionchief: 3, bonebreaker: 3, bloodidol: 3, scarredvet: 2, cull: 2, hellfire: 2 } },
  { id: 'p-h2', name: 'Ashfang Horde — Blood Rites', cards: { paineater: 3, bloodletter: 3, cinderimp: 3, blooddrum: 3, bleedingogre: 3, gorehound: 3, cavetroll: 3, pitfighter: 3, scarredvet: 3, rainblood: 2, cuts: 2, hellfire: 2 } },
  { id: 'p-x1', name: 'Exanimati — The Mist', cards: { gravewisp: 3, mourner: 3, ashenpenitent: 3, wakecandle: 3, lanternwisp: 3, corpsecandle: 3, strix: 3, bellringer: 2, shadeshepherd: 2, reaper: 2, gravetoll: 2, lastrites: 2, massgrave: 2, danse: 2, debt: 2 } },
  { id: 'p-x2', name: 'Exanimati — The Returned', cards: { bonethrall: 3, labourer: 3, barrowrevenant: 3, embalmer: 3, tombwarden: 3, ninthknight: 3, weepingbride: 2, mardoc: 2, banner: 2, clerk: 2, embalming: 3, lastrites: 2 } },
  { id: 'p-g1', name: 'Siegeworks — Big Guns', cards: { g_loader: 3, g_monkey: 3, g_ballista: 3, g_mangonel: 3, g_stone: 3, g_firepot: 3, g_mantlet: 3, g_wagon: 3, g_mastergun: 2, g_ordnance: 2, g_volley: 2, g_makeready: 2, g_breach: 2 } },
  { id: 'p-g2', name: 'Siegeworks — Walls and Sappers', cards: { g_mantlet: 3, g_gabion: 3, g_palisade: 3, g_sapper: 3, g_architect: 2, g_sappercap: 2, g_pioneer: 3, g_wagon: 3, g_handgunner: 3, g_arbalist: 3, g_fortify: 2, g_brace: 2, g_demolish: 1 } },
  { id: 'p-r1', name: 'Arcanists — Spark College', cards: { r_initiate: 3, r_apprentice: 3, r_familiar: 3, r_scribe: 3, r_conduit: 3, r_well: 3, r_prodigy: 2, r_stormcaller: 2, r_kindle: 3, r_brilliance: 2, r_firebolt: 3, r_chain: 2, r_study: 2 } },
  { id: 'p-r2', name: 'Arcanists — Golems and Wards', cards: { r_alchemist: 3, r_artificer: 3, r_golemist: 2, r_wardmage: 3, r_sentinel: 3, r_spellguard: 3, r_mentor: 2, r_archivist: 2, r_conjure: 3, r_lesson2: 3, r_mirrorshield: 2, r_surge: 3, r_fireball: 2 } },
  { id: 'p-w1', name: 'Wanderers — Riders of the Steppe', cards: { w_outrider: 3, w_lancer: 3, w_raider: 3, w_harrier: 3, w_beacon: 3, w_mule: 3, w_wagon: 3, w_pathfinder: 2, w_raiderchief: 2, w_windseer: 2, w_ride: 3, w_shot: 3, w_bolas: 2 } },
  { id: 'p-w2', name: 'Wanderers — Caravans and Exiles', cards: { w_camelteam: 3, w_caravanmaster: 2, w_merchant: 3, w_trader: 3, w_spearman: 3, w_guard: 3, w_elder: 2, w_sweeper: 3, w_khan: 2, w_exile: 3, w_trade: 2, w_volley: 2, w_mend: 2 } },
  { id: 'p-e1', name: 'Echoes — Mirror Host', cards: { e_twin: 3, e_mirror: 3, e_reflect: 3, e_resonator: 3, e_lens: 2, e_seer: 3, e_oldman: 3, e_loopknight: 3, e_chronarch: 1, e_echospell: 3, e_chorus: 2, e_pastblow: 3, e_rewind: 2 } },
  { id: 'p-e2', name: 'Echoes — Chroniclers', cards: { e_acolyte: 3, e_scribe: 3, e_chronicler: 3, e_conductor: 2, e_recaller: 2, e_sentinel: 3, e_oldman: 3, e_oracle: 3, e_paradox: 2, e_timekeeper: 2, e_remember: 2, e_twice: 3, e_again: 2, e_rewind: 1 } },
  { id: 'p-m1', name: 'Monoliths — Waking Spirits', cards: { m_shrine: 3, m_obelisk: 3, m_cairn: 3, m_spiritcaller: 3, m_arch: 2, m_hearth: 3, m_effigy: 3, m_sunpyramid: 1, m_oraclestone: 2, m_awaken: 3, m_rally: 2, m_sunbeam: 3, m_inscribe: 2 } },
  { id: 'p-m2', name: 'Monoliths — The Stone Line', cards: { m_totem: 3, m_pillar: 3, m_menhir: 3, m_dolmen: 3, m_statue: 3, m_hearth: 3, m_wall: 2, m_ancestor: 2, m_waking: 2, m_ley: 3, m_rockfall: 3, m_consecrate: 2, m_judgement: 2 } },
  { id: 'p-c1', name: 'Horologers — The Gear Train', cards: { c_ticker: 3, c_cogsoldier: 3, c_mainspring: 3, c_ratchet: 3, c_drummer: 2, c_gearsmith: 2, c_escapement: 2, c_foundry: 2, c_tower: 1, c_orrery: 1, c_horologer: 1, c_key: 3, c_trainwind: 2, c_fullwind: 2, c_boiler: 3, c_draughts: 2 } },
  { id: 'p-c2', name: 'Horologers — The Scrap Yard', cards: { c_spentspring: 3, c_bomb: 3, c_scrapper: 3, c_salvager: 2, c_partsman: 2, c_scrapgolem: 2, c_mistress: 1, c_colossus: 1, c_journeyman: 1, c_rewinder: 2, c_sentinel: 2, c_key: 3, c_strip: 1, c_unwind: 1, c_rights: 1, c_pendulum: 2, c_mender: 1, c_tighten: 3, c_boiler: 2, c_patron: 1, c_gate: 2 } },
  { id: 'p-d1', name: 'Sunfeeders — The Cutting Rain', cards: { d_knifedancer: 3, d_youth: 3, d_jaguarscout: 3, d_flintcutter: 2, d_tollwarrior: 2, d_jaguar: 3, d_obsidianknight: 2, d_eagle: 2, d_heartpriest: 2, d_jaguarknight: 1, d_executioner: 1, d_cut: 3, d_heart: 3, d_rain: 2, d_codex: 2 } },
  { id: 'p-d2', name: 'Sunfeeders — The Temple Steps', cards: { d_victim: 3, d_marigold: 3, d_captivetaker: 2, d_bloodletter: 2, d_sundancer: 3, d_altarpriest: 3, d_priestess: 1, d_rackkeeper: 1, d_lady: 1, d_stepspriest: 2, d_templeguard: 2, d_conch: 1, d_suneater: 1, d_captives: 2, d_drop: 1, d_path: 1, d_feed: 2, d_rain: 2, d_heart: 2, d_wailer: 1, d_tribute: 3 } },
  { id: 'p-a1', name: 'Impi — The Wave', cards: { a_runner: 3, a_warrior: 3, a_spearboy: 3, a_drummer: 2, a_induna: 2, a_induna2: 2, a_twinspear: 2, a_bushman: 2, a_regdrum: 2, a_praisesinger: 1, a_regiment: 2, a_warsong: 3, a_again: 2, a_onrush: 2, a_rally: 1, a_hornwarrior: 2, a_stab: 1, a_chest: 3 } },
  { id: 'p-a2', name: 'Impi — Horns and Loins', cards: { a_hornboy: 3, a_hornwarrior: 3, a_chest: 3, a_loinboy: 3, a_loinwarrior: 3, a_horncaptain: 1, a_oldbull: 1, a_kingspear: 1, a_hornrunner: 2, a_reserveleader: 2, a_loinvet: 2, a_chestcap: 1, a_charge: 2, a_advance: 2, a_stab: 2, a_raider: 2, a_raid: 2, a_stabber: 2 } },
  { id: 'p-b1', name: 'Hospice Knights — The Bastion', cards: { b_squire: 3, b_sergeant: 3, b_shieldbro: 3, b_knight: 3, b_bastionguard: 2, b_nurse: 3, b_orderly: 2, b_chaplain: 2, b_castellan: 1, b_mother: 1, b_grandmaster: 1, b_flagbearer: 2, b_mend: 3, b_bookhours: 2, b_prayer: 2, b_granary: 3, b_penitent: 2, b_harden: 1 } },
  { id: 'p-b2', name: 'Hospice Knights — The Thorn Hedge', cards: { b_thorn: 3, b_spikeshield: 3, b_watch: 2, b_gatekeeper: 2, b_thornknight: 3, b_sortieknight: 2, b_challenger: 2, b_sortiecap: 1, b_galley: 1, b_hedge: 1, b_marshal: 1, b_challenge: 1, b_feint: 1, b_sortie: 1, b_bookhours: 1, b_victualler: 2, b_bastionguard: 2, b_shieldbro: 2, b_sergeant: 3, b_mend: 2, b_orderly: 1, b_granary: 1 } },
  { id: 'p-s1', name: 'Star Priests — Fire from the Ziggurat', cards: { s_stargazer: 3, s_astrologer: 3, s_ziggurat: 2, s_highastro: 1, s_starseer: 2, s_exorcist: 3, s_stormcaller: 2, s_lfire: 3, s_lstorm: 2, s_firebolt: 3, s_starfall: 2, s_burn: 3, s_reading: 2, s_tithespell: 2, s_templeguard: 3 } },
  { id: 'p-s2', name: 'Star Priests — The Omen Guards', cards: { s_omenchild: 3, s_bullcalf: 3, s_sealbearer: 2, s_bullman: 3, s_bullgate: 1, s_ward: 2, s_kingseer: 1, s_starofseven: 1, s_chiefscribe: 1, s_lward: 3, s_blessing: 3, s_quicksign: 3, s_charmspell: 3, s_invoke: 2, s_laying: 2, s_reading: 2, s_lfire: 2, s_granary: 3 } },
  { id: 'p-o1', name: 'Rootkin — The Thicket', cards: { o_acorn: 3, o_seedpod: 3, o_hazel: 3, o_mushring: 2, o_leaflitter: 2, o_toadstool: 3, o_mother: 1, o_druid: 1, o_elder: 2, o_compost: 1, o_scatter: 3, o_fall: 2, o_rain: 2, o_whisper: 2, o_mossbed: 2, o_rootling: 3 } },
  { id: 'p-o2', name: 'Rootkin — The Old Grove', cards: { o_youngoak: 3, o_rowan: 3, o_oak: 3, o_ash: 2, o_beech: 2, o_pine: 2, o_deeproot: 1, o_eldest: 1, o_yew: 1, o_rootling: 3, o_nettle: 2, o_vines: 2, o_growth: 3, o_whisper: 2, o_mossbed: 3, o_ivy: 1, o_seedpod: 3 } },
  { id: 'p-l1', name: 'The Long Guns — The Grand Battery', cards: { l_mortar: 3, l_stokes: 2, l_battery: 3, l_greatgun: 2, l_howitzergreat: 1, l_depot: 3, l_runner: 2, l_quarter: 2, l_infantry: 3, l_private: 3, l_gunner: 2, l_bombardier: 2, l_qmgeneral: 1, l_barrage: 2, l_orders: 2, l_observer: 3 } },
  { id: 'p-l2', name: 'The Long Guns — Spot and Strike', cards: { l_observer: 3, l_spotter: 2, l_flare: 2, l_fieldgun: 3, l_sniper: 2, l_howitzer: 3, l_chiefobs: 1, l_major: 1, l_sergeant: 2, l_veteran: 2, l_infantry: 3, l_sandbag: 2, l_spotround: 3, l_overthetop: 2, l_longrange: 2, l_dig: 2, l_depot: 3 } },
];

/** Decks saved from the AI lab ("Use in the game"), up to 4 per faction (p-<faction>1 to p-<faction>4), take the place of
 *  the premade lists in this browser, the 3rd and 4th as premades of their own: the game, the scenarios and the lab read
 *  the same store. The lab's workers have no browser store and get the saved decks with their program. */
const PREMADE_PER_FACTION = 4;
const PREMADE_SAVED_STORE = 'threeBases.savedPremades';
const PREMADE_SAVED = (() => {
  try {
    if (typeof localStorage !== 'undefined') return JSON.parse(localStorage.getItem(PREMADE_SAVED_STORE) || 'null');
    return (typeof self !== 'undefined' && self.PREMADE_SAVED_DATA) || null;
  } catch (e) { return null; }
})();
if (PREMADE_SAVED && PREMADE_SAVED.decks) for (const fac of Object.values(DECKS).map(d => d.fac)) for (let i = 1; i <= PREMADE_PER_FACTION; i++) {
  const id = `p-${fac}${i}`, s = PREMADE_SAVED.decks[id];
  if (!s || !s.cards) continue;
  const cards = Object.fromEntries(Object.entries(s.cards).filter(([k, n]) => CARDS[k] && !CARDS[k].token && CARDS[k].fac === fac && n > 0));
  const n = Object.values(cards).reduce((a, b) => a + b, 0);
  if (n < 30 || n > 40 || Object.values(cards).some(x => x > 3)) continue;
  const d = PREMADE.find(x => x.id === id);
  if (d) { d.cards = cards; d.name = s.name || d.name; d.saved = true; continue; }
  const after = PREMADE.map(x => x.id).filter(x => x.startsWith('p-' + fac)).pop();   // next to the faction's other premades
  PREMADE.splice(after ? PREMADE.findIndex(x => x.id === after) + 1 : PREMADE.length, 0, { id, name: s.name || id, cards, saved: true });
}
