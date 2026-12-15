(function () {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  function toast(msg) {
    const t = $("#toast");
    if (!t) return;
    t.textContent = msg;
    t.classList.add("is-visible");
    clearTimeout(toast._id);
    toast._id = setTimeout(() => t.classList.remove("is-visible"), 2200);
  }

  // ปุ่มเชื่อมต่อ
  const connect = $("#connect-btn");
  if (connect) {
    connect.addEventListener("click", () => {
      const pending = connect.getAttribute("aria-pressed") === "true";
      connect.setAttribute("aria-pressed", String(!pending));
      connect.textContent = pending ? "เชื่อมต่อ" : "รอดำเนินการ";
      toast(pending ? "ยกเลิกคำเชิญแล้ว" : "ส่งคำเชิญแล้ว");
    });
  }

  // ข้อความ "ข้อมูลเบื้องต้น" ย่อ/ขยาย
  const about = $("#about");
  const toggle = $("#about-toggle");
  if (about && toggle) {
    about.classList.add("is-clamped");
    if (about.scrollHeight > about.clientHeight + 2) {
      toggle.hidden = false;
    } else {
      about.classList.remove("is-clamped");
    }
    toggle.addEventListener("click", () => {
      const open = about.classList.toggle("is-clamped") === false;
      toggle.textContent = open ? "แสดงน้อยลง" : "…ดูเพิ่มเติม";
    });
  }

  // รับรองทักษะ
  $$(".endorse").forEach((btn) => {
    btn.addEventListener("click", () => {
      const on = btn.getAttribute("aria-pressed") === "true";
      btn.setAttribute("aria-pressed", String(!on));
      btn.textContent = on ? "รับรองทักษะ" : "รับรองแล้ว ✓";
    });
  });

  // หน้าต่างข้อมูลติดต่อ
  $$("[data-open]").forEach((b) =>
    b.addEventListener("click", () => {
      const d = document.getElementById(b.dataset.open);
      if (d && d.showModal) d.showModal();
    })
  );
  $$("dialog").forEach((d) => {
    d.addEventListener("click", (e) => { if (e.target === d) d.close(); });
    const x = $("[data-close]", d);
    if (x) x.addEventListener("click", () => d.close());
  });

  // คัดลอกลิงก์ / พิมพ์
  const urlEl = $("#public-url");
  if (urlEl) urlEl.textContent = window.location.href;
  const copy = $("#copy-url");
  if (copy) {
    copy.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(window.location.href);
        toast("คัดลอกลิงก์แล้ว");
      } catch (_) {
        toast("คัดลอกไม่สำเร็จ ลองคัดลอกจากแถบที่อยู่");
      }
    });
  }
  const print = $("#print-btn");
  if (print) print.addEventListener("click", () => window.print());

  // ค้นหาในโปรไฟล์
  const search = $("#search");
  const sections = $$(".searchable");
  if (search && sections.length) {
    const clear = () => $$("mark").forEach((m) => m.replaceWith(document.createTextNode(m.textContent)));
    search.addEventListener("input", () => {
      const q = search.value.trim().toLowerCase();
      clear();
      sections.forEach((s) => {
        s.normalize();
        if (!q) { s.classList.remove("is-hidden"); return; }
        const hit = s.textContent.toLowerCase().includes(q);
        s.classList.toggle("is-hidden", !hit);
        if (hit) {
          const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
          const nodes = [];
          while (walker.nextNode()) nodes.push(walker.currentNode);
          nodes.forEach((n) => {
            const i = n.textContent.toLowerCase().indexOf(q);
            if (i < 0) return;
            const mark = document.createElement("mark");
            const mid = n.splitText(i);
            mid.splitText(q.length);
            mid.parentNode.replaceChild(mark, mid);
            mark.appendChild(mid);
          });
        }
      });
    });
  }
})();
