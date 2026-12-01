import React, { useEffect, useState } from 'react';
import {
  LayoutDashboard,
  Database,
  Users,
  Brain,
  Shield,
  Activity,
  Share2,
  BarChart2,
  PieChart,
  FileText,
  Menu,
  X,
  ArrowLeft,
} from 'lucide-react';
import WelcomeScreen from './components/WelcomeScreen';
import Overview from './pages/Overview';
import DataOverview from './pages/DataOverview';
import PatientMatching from './pages/PatientMatching';
import MRIRadiomics from './pages/MRIRadiomics';
import ImmuneAnalysis from './pages/ImmuneAnalysis';
import ImmunePatterns from './pages/ImmunePatterns';
import MultimodalModel from './pages/MultimodalModel';
import SurvivalResults from './pages/SurvivalResults';
import SHAP from './pages/SHAP';
import ResearchSummary from './pages/ResearchSummary';

const navGroups = [
  {
    label: 'Framework',
    items: [
      { name: 'Overview', id: 'overview', icon: LayoutDashboard },
      { name: 'Data Overview', id: 'data', icon: Database },
      { name: 'Patient Matching', id: 'matching', icon: Users },
    ],
  },
  {
    label: 'Modalities',
    items: [
      { name: 'MRI Radiomics', id: 'mri', icon: Brain },
      { name: 'Immune Analysis', id: 'immune', icon: Shield },
      { name: 'Immune Patterns', id: 'patterns', icon: Activity },
    ],
  },
  {
    label: 'Modeling & Evaluation',
    items: [
      { name: 'Multimodal Model', id: 'model', icon: Share2 },
      { name: 'Survival Results', id: 'survival', icon: BarChart2 },
      { name: 'SHAP Explainability', id: 'shap', icon: PieChart },
      { name: 'Research Summary', id: 'summary', icon: FileText },
    ],
  },
];

const allNavItems = navGroups.flatMap((group) =>
  group.items.map((item) => ({ ...item, group: group.label }))
);

const validTabIds = new Set(allNavItems.map((item) => item.id));

function getBasePath() {
  const raw = import.meta.env.BASE_URL || '/';
  return raw.endsWith('/') ? raw : `${raw}/`;
}

function getRouteFromLocation() {
  if (typeof window === 'undefined') {
    return { showWelcome: true, activeTab: 'overview' };
  }

  const params = new URLSearchParams(window.location.search);
  const redirectedPath = params.get('p');
  if (redirectedPath) {
    const cleanRedirect = redirectedPath.replace(/^\/+|\/+$/g, '').split('/').pop();
    if (cleanRedirect && validTabIds.has(cleanRedirect)) {
      window.history.replaceState({}, '', `${getBasePath()}${cleanRedirect}`);
      return { showWelcome: false, activeTab: cleanRedirect };
    }
  }

  const hashSegment = window.location.hash.replace(/^#\/?/, '').split('/')[0];
  if (hashSegment && validTabIds.has(hashSegment)) {
    return { showWelcome: false, activeTab: hashSegment };
  }

  const basePath = getBasePath();
  let pathname = window.location.pathname || '/';
  if (basePath !== '/' && pathname.startsWith(basePath)) {
    pathname = pathname.slice(basePath.length);
  }
  const segment = pathname.replace(/^\/+|\/+$/g, '').split('/').pop();
  if (segment && validTabIds.has(segment)) {
    return { showWelcome: false, activeTab: segment };
  }

  return { showWelcome: true, activeTab: 'overview' };
}

function App() {
  const initialRoute = getRouteFromLocation();
  const [showWelcome, setShowWelcome] = useState(initialRoute.showWelcome);
  const [activeTab, setActiveTab] = useState(initialRoute.activeTab);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  useEffect(() => {
    const onPopState = () => {
      const next = getRouteFromLocation();
      setShowWelcome(next.showWelcome);
      setActiveTab(next.activeTab);
      setMobileMenuOpen(false);
    };

    window.addEventListener('popstate', onPopState);
    window.addEventListener('hashchange', onPopState);
    return () => {
      window.removeEventListener('popstate', onPopState);
      window.removeEventListener('hashchange', onPopState);
    };
  }, []);

  const syncBrowserUrl = (tabId) => {
    const basePath = getBasePath();
    const targetUrl = tabId ? `${basePath}${tabId}` : basePath;
    if (window.location.pathname !== targetUrl || window.location.hash) {
      window.history.pushState({ tab: tabId || null }, '', targetUrl);
    }
  };

  const handleEnterDashboard = (targetTab = 'overview') => {
    setActiveTab(targetTab);
    setShowWelcome(false);
    setMobileMenuOpen(false);
    syncBrowserUrl(targetTab);
  };

  const handleSelectTab = (id) => {
    setActiveTab(id);
    setShowWelcome(false);
    setMobileMenuOpen(false);
    syncBrowserUrl(id);
  };

  const handleReturnWelcome = () => {
    setShowWelcome(true);
    setMobileMenuOpen(false);
    syncBrowserUrl(null);
  };

  const activeMeta =
    allNavItems.find((item) => item.id === activeTab) || allNavItems[0];

  const renderContent = () => {
    switch (activeTab) {
      case 'overview':
        return <Overview onNavigate={handleSelectTab} />;
      case 'data':
        return <DataOverview />;
      case 'matching':
        return <PatientMatching />;
      case 'mri':
        return <MRIRadiomics />;
      case 'immune':
        return <ImmuneAnalysis />;
      case 'patterns':
        return <ImmunePatterns />;
      case 'model':
        return <MultimodalModel />;
      case 'survival':
        return <SurvivalResults />;
      case 'shap':
        return <SHAP />;
      case 'summary':
        return <ResearchSummary />;
      default:
        return <Overview onNavigate={handleSelectTab} />;
    }
  };

  if (showWelcome) {
    return <WelcomeScreen onEnter={handleEnterDashboard} />;
  }

  const sidebarContent = (
    <div className="flex flex-col h-full bg-[#2D3A5E] text-[#FFFDFB]">
      {/* Brand header */}
      <div className="px-5 pt-6 pb-5 border-b border-white/10">
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-3 min-w-0">
            <div className="h-9 w-9 rounded-xl bg-white/10 border border-[#D7C6FF]/25 flex items-center justify-center shrink-0">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <circle cx="8" cy="8" r="4" fill="#8FA9FF" />
                <circle cx="16" cy="16" r="4" fill="#FBE7F1" />
                <path d="M11.2 10.2L13.8 13.8" stroke="#D7C6FF" strokeWidth="2" strokeLinecap="round" />
              </svg>
            </div>
            <div className="min-w-0">
              <h1 className="font-display text-base font-bold text-[#FFFDFB] leading-tight truncate">
                GBM Multimodal
              </h1>
              <p className="text-[11px] text-[#D7C6FF] truncate mt-0.5">
                Radiogenomic Survival
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={() => setMobileMenuOpen(false)}
            className="lg:hidden p-1.5 rounded-lg text-[#D7C6FF] hover:bg-white/10 hover:text-white cursor-pointer"
            aria-label="Close navigation menu"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        <button
          type="button"
          onClick={handleReturnWelcome}
          className="mt-4 w-full flex items-center justify-center gap-2 rounded-lg border border-white/15 bg-white/5 hover:bg-white/10 px-3 py-1.5 text-xs font-medium text-[#D7C6FF] hover:text-[#FFFDFB] transition-colors cursor-pointer"
        >
          <ArrowLeft className="h-3.5 w-3.5" />
          <span>Welcome Screen</span>
        </button>
      </div>

      {/* Grouped Navigation */}
      <nav className="flex-1 overflow-y-auto px-3.5 py-5 space-y-6" aria-label="Dashboard Navigation">
        {navGroups.map((group) => (
          <div key={group.label}>
            <p className="px-3 mb-2 text-[10px] font-bold uppercase tracking-[0.12em] text-[#D7C6FF]/80">
              {group.label}
            </p>
            <div className="space-y-1">
              {group.items.map((item) => {
                const Icon = item.icon;
                const isActive = activeTab === item.id;
                return (
                  <button
                    key={item.id}
                    type="button"
                    onClick={() => handleSelectTab(item.id)}
                    className={`w-full flex items-center gap-3 px-3 py-2.5 text-[13.5px] rounded-xl transition-all duration-150 cursor-pointer text-left ${
                      isActive
                        ? 'bg-[#8FA9FF] text-[#2D3A5E] font-semibold shadow-sm'
                        : 'text-[#FFFDFB]/82 font-medium hover:bg-white/10 hover:text-[#FFFDFB]'
                    }`}
                  >
                    <Icon
                      className={`h-[18px] w-[18px] shrink-0 ${
                        isActive ? 'text-[#2D3A5E]' : 'text-[#D7C6FF]'
                      }`}
                      strokeWidth={isActive ? 2.2 : 1.8}
                    />
                    <span className="truncate">{item.name}</span>
                  </button>
                );
              })}
            </div>
          </div>
        ))}
      </nav>

      {/* Sidebar footer */}
      <div className="p-4 border-t border-white/10">
        <div className="rounded-xl bg-white/8 border border-[#D7C6FF]/20 p-3.5">
          <p className="text-[11px] font-semibold text-[#FBE7F1] uppercase tracking-wider mb-1">
            Research Prototype
          </p>
          <p className="text-[11.5px] text-[#FFFDFB]/75 leading-relaxed">
            Not a clinical diagnostic or treatment recommendation system.
          </p>
        </div>
      </div>
    </div>
  );

  return (
    <div className="flex h-screen bg-[#FFFDFB] text-[#2D3A5E] overflow-hidden font-sans">
      {/* Desktop Sidebar */}
      <aside className="hidden lg:block w-72 shrink-0 h-full border-r border-[#2D3A5E]/15 z-20">
        {sidebarContent}
      </aside>

      {/* Mobile Drawer */}
      {mobileMenuOpen && (
        <div className="fixed inset-0 z-40 lg:hidden flex">
          <div
            className="fixed inset-0 bg-[#2D3A5E]/40"
            onClick={() => setMobileMenuOpen(false)}
            aria-hidden="true"
          />
          <aside className="relative w-72 max-w-[85vw] h-full shadow-2xl z-50">
            {sidebarContent}
          </aside>
        </div>
      )}

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col h-full min-w-0 overflow-hidden bg-[#FFFDFB]">
        {/* Clean Top Context Bar */}
        <header className="shrink-0 h-16 bg-white/85 border-b border-[#2D3A5E]/10 px-4 sm:px-8 flex items-center justify-between gap-4">
          <div className="flex items-center gap-3 min-w-0">
            <button
              type="button"
              onClick={() => setMobileMenuOpen(true)}
              className="lg:hidden p-2 rounded-xl border border-[#2D3A5E]/15 bg-[#FFFDFB] text-[#2D3A5E] hover:bg-[#F3F6FF] cursor-pointer"
              aria-label="Open navigation menu"
            >
              <Menu className="h-5 w-5" />
            </button>
            <div className="flex items-center gap-2 text-xs sm:text-sm min-w-0">
              <span className="hidden sm:inline font-medium text-[#6B7694]">
                {activeMeta.group}
              </span>
              <span className="hidden sm:inline text-[#2D3A5E]/25">/</span>
              <span className="font-display font-bold text-[#2D3A5E] truncate">
                {activeMeta.name}
              </span>
            </div>
          </div>

          <div className="flex items-center gap-2.5 shrink-0">
            <span className="hidden sm:inline-flex items-center gap-1.5 rounded-full bg-[#F3F6FF] border border-[#8FA9FF]/45 px-3 py-1 text-xs font-medium text-[#2D3A5E]">
              <span className="h-1.5 w-1.5 rounded-full bg-[#8FA9FF]" />
              TCGA-GBM · BraTS
            </span>
            <span className="inline-flex items-center rounded-full bg-[#FBE7F1] border border-[#2D3A5E]/10 px-3 py-1 font-mono text-xs font-semibold text-[#2D3A5E]">
              n = 20 cohort
            </span>
          </div>
        </header>

        {/* Scrollable page body */}
        <main className="flex-1 overflow-y-auto px-4 sm:px-8 py-7 sm:py-8">
          <div className="max-w-5xl mx-auto pb-12">{renderContent()}</div>
        </main>
      </div>
    </div>
  );
}

export default App;
