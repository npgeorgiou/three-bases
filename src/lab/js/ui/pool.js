/* ---------- game workers: a pool that plays games in parallel, with a time cap per game ---------- */
class Pool {
  constructor(size, nets, nextJob, onResult, onFail) {
    this.nextJob = nextJob; this.onResult = onResult; this.onFail = onFail; this.workers = []; this.stopped = false;
    this.nets = nets; this.size = 0;
    this.awake = false;                                               // whether this pool keeps the tab awake (it has games running)
    this.watch = setInterval(() => this.stopSlow(), 10000);
    this.resize(size);
  }
  /** A game still running after GAME_TIME_CAP ends unfinished, like one past the round or action cap (a loss for both):
   *  its worker is replaced, and the game's decks and seed are reported so it can be played again to see why. */
  stopSlow() {
    if (this.stopped) return;
    for (const w of this.workers.filter(x => x.job && Date.now() - x.since > GAME_TIME_CAP)) {
      const job = w.job;
      w.job = null; this.drop(w); if (!w.retiring) this.addWorker();
      reportError(`A game ran over ${GAME_TIME_CAP / 60000} minutes and was ended unfinished: ${(job.decks || []).map(d => (DECKS[d] ? DECKS[d].name : d)).join(' against ')} (seed ${job.seed}). Tell Claude these decks and the seed.`);
      console.error('Game ended unfinished after the time cap', JSON.stringify({ decks: job.decks, lists: job.lists, seed: job.seed, specs: job.specs }));
      this.onResult({ type: 'game', key: job.key, winner: 'none', rounds: 0, randoms: 0, played: [[], []], asked: 0, same: 0, ms: [0, 0], timedOut: true }, job);
    }
    this.feed();
  }
  addWorker() {
    const w = newWorker();
    w.postMessage({ type: 'nets', nets: this.nets });
    const after = () => { if (w.retiring) this.drop(w); if (!this.stopped) this.feed(); };
    w.onmessage = e => {
      const job = w.job;
      w.job = null;
      if (!this.stopped && job) this.onResult(e.data, job);         // a result with no job waiting for it is ignored
      after();
    };
    w.onerror = e => {
      e.preventDefault();
      const job = w.job;
      w.job = null;
      if (!this.stopped) this.onFail(job, e.message || 'unknown error');
      after();
    };
    this.workers.push(w);
  }
  drop(w) { w.terminate(); this.workers = this.workers.filter(x => x !== w); }
  /** Change the number of game workers. Idle ones are removed at once; busy ones finish their game first. */
  resize(n) {
    this.size = n;
    const live = () => this.workers.filter(w => !w.retiring);
    while (live().length < n) this.addWorker();
    while (live().length > n) {
      const l = live(), w = l.find(x => !x.job) || l[l.length - 1];
      w.retiring = true;
      if (!w.job) this.drop(w);
    }
    this.feed();
  }
  feed() {
    for (const w of this.workers) {
      if (w.job || w.retiring || this.stopped) continue;
      const job = this.nextJob();
      if (!job) continue;
      w.job = job; w.since = Date.now();
      w.postMessage({ type: 'game', key: job.key, specs: job.specs, decks: job.decks, record: !!job.record,
        roundCap: ROUND_CAP, actionCap: ACTION_CAP, search: job.search || 0, next: job.next || null,
        replay: job.replay, seed: job.seed, lists: job.lists, agree: !!job.agree });
    }
    this.wake(!this.stopped && this.busy());
  }
  busy() { return this.workers.some(w => w.job); }
  /** A message every worker gets now and every new worker first. */
  /** Stop the games whose job matches: their workers are replaced by fresh ones, which take new games. */
  cancel(match) {
    for (const w of this.workers.filter(x => x.job && match(x.job))) { w.job = null; this.drop(w); if (!w.retiring) this.addWorker(); }
    this.feed();
  }
  setNets(nets) { this.nets = nets; for (const w of this.workers) w.postMessage({ type: 'nets', nets }); }
  /** Keep the tab awake exactly while this pool has games running. */
  wake(on) { if (on !== this.awake) { this.awake = on; keepAwake(on); } }
  stop() { clearInterval(this.watch); this.wake(false); this.stopped = true; for (const w of this.workers) w.terminate(); this.workers = []; }
}
